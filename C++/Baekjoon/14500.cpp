#include <iostream>
using namespace std;

int arr[500][500];
int visited[500][500];
int dx[4] = { 0, 0, -1, 1 };
int dy[4] = { 1, -1, 0, 0 };
int n, m, ans;

void dfs(int y, int x, int num, int sum) {
    sum += arr[y][x];
    visited[y][x] = 1;

    if (num == 4) {
        if (sum > ans) {
            ans = sum;
        }
        visited[y][x] = 0;
        return;
    }

    for (int i = 0; i < 4; i++) {
        int dix = x + dx[i];
        int diy = y + dy[i];
        if (dix >= 0 && dix < m && diy >= 0 && diy < n) {
            if (!visited[diy][dix]) {
                dfs(diy, dix, num + 1, sum);
            }
        }
    }
    visited[y][x] = 0;
}

//T같은 경우 방향을 3개로만 설정
void T(int y, int x) {
    for (int i = 0; i < 4; i++) {
        int sum = arr[y][x];
        for (int j = 0; j < 4; j++) {
            if (j == i) continue;
            int diy = y + dy[j];
            int dix = x + dx[j];
            
            if (dix >= 0 && dix < m && diy >= 0 && diy < n) {
                sum += arr[diy][dix];
            }
        }
        if (sum > ans) {
            ans = sum;
        }
    }
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    cin >> n >> m;

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> arr[i][j];
        }
    }

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dfs(i, j, 1, 0);
            T(i, j);
        }
    }

    cout << ans;
}