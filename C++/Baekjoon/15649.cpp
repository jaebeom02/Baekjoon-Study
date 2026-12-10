#include <iostream>
#include <vector>
#include <algorithm>
#define MAX 9
using namespace std;

int n, m;
int arr[MAX] = { 0, };
bool visited[MAX] = { 0, };
int input[MAX] = { 0, };

void dfs(int num, int cnt) {
	if (cnt == m) {
		for (int i = 0; i < m; i++) {
			cout << arr[i] << " ";
		}
		cout << "\n";
		return;
	}
	int tmp = 0;
	for (int i = num; i < n; i++) {
		if (!visited[i] && tmp != input[i]) {
			visited[i] = true;
			tmp = input[i];
			arr[cnt] = input[i];
			visited[i] = false;
			dfs(i, cnt + 1);
		}
	}
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);

	cin >> n >> m;

	for (int i = 0; i < n; i++) {
		cin >> input[i];
	}
	sort(input, input + n);
	dfs(0, 0);
	return 0;
}