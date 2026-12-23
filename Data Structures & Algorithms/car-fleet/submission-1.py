class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        collection = []
        for tup in zip(position, speed):
            collection.append(tup)

        collection = sorted(collection,  reverse=True)

        fleet_count = 0
        last_fleet_time = float("-inf")
        
        for car in collection:
            time = (target - car[0]) / car[1]
            if time > last_fleet_time:
                print(car,  time)
                fleet_count += 1
                last_fleet_time = time
        
        return fleet_count
