class UndergroundSystem {
public:
    unordered_map<int,pair<string,int>> hmap;
    unordered_map<string,pair<long long,int>> dirs;
    UndergroundSystem() {}

    void checkIn(int id, string stationName, int t) {
        hmap[id] = {stationName,t};
    }
    void checkOut(int id, string stationName, int t) {
        auto [station,start] = hmap[id];
        hmap.erase(id); 
        int totaltime = t-start; 
        dirs[station+" " + stationName].first+=totaltime; 
        dirs[station+" " + stationName].second++; 
    }
    double getAverageTime(string startStation, string endStation) {
        string key = startStation +" "+ endStation;
        auto& [totalduration,ct] = dirs[key]; 
        double avg = (double)totalduration/ct; 
        return avg;
    }
};
