#include <iostream>
#include <algorithm>
using namespace std;

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);

	int t, n;
	cin >> t;
	int sticker[2][100001] = { 0 , };
	int dp[2][100001] = { 0 , };

	for (int i = 0; i < t; i++) {
		cin >> n;
		for (int j = 0; j < 2; j++) {
			for (int k = 0; k < n; k++) {
				cin >> sticker[j][k];
			}
		}
		dp[0][0] = 0;
		dp[1][0] = 0;
		dp[0][1] = sticker[0][1];
		dp[1][1] = sticker[1][1];

		for (int p = 2; p < n + 1; p++) {
			dp[0][p] = sticker[0][p] + max(dp[1][p - 1], dp[1][p - 2]);
			dp[1][p] = sticker[1][p] + max(dp[0][p - 1], dp[0][p - 2]);
		}
		cout << max(dp[0][n], dp[1][n]) << "\n";
	}
}