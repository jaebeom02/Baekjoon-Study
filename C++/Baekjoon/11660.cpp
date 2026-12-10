#include <iostream>
using namespace std;

int graph[1025][1025];


int main() {
	int n, m;
	cin >> n >> m;
	int x1, y1, x2, y2;

	for (int i = 0; i < n; i++) {
		for (int j = 0; j < n; j++) {
			cin >> graph[i][j];
		}
	}

	for (int i = 0; i < m; i++) {
		cin >> x1 >> y1 >> x2 >> y2;
	}

	return 0;
}