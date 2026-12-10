#include <iostream>
#include <queue>
#include <vector>
#define MAX 1001
#define BMAX 100001
#define INF 987654321
using namespace std;

int n, m;
vector<pair<int, int>> bus[MAX];
int start_city, arrive_city;
int dist[MAX];

void Input() {
	cin >> n >> m;
	
	for (int i = 0; i < m; i++) {
		int first_city, second_city, bus_cost;
		cin >> first_city >> second_city >> bus_cost;
		bus[first_city].push_back({ second_city, bus_cost });
	}
	
	cin >> start_city >> arrive_city;
	
	for (int i = 1; i <= n; i++) {
		dist[i] = INF;
	}
}

void Dijkstra() {
	priority_queue<pair<int, int>> pq;
	pq.push({ 0, start_city });
	dist[start_city] = 0;
	
	while (!pq.empty()) {
		int cost = -pq.top().first;
		int cur = pq.top().second;
		pq.pop();
		if (dist[cur] < cost) continue; //방문확인
		for (int i = 0; i < bus[cur].size(); i++) {
			int next = bus[cur][i].first;
			int ncost = cost + bus[cur][i].second;
			if (dist[next] > ncost) {
				dist[next] = ncost;
				pq.push({ -ncost, next });
			}
		}
	}
	cout << dist[arrive_city] << "\n";
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	Input();
	Dijkstra();
	return 0;
}