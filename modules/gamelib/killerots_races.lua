-- Creatures of KillerOTS that the official staticdata does not know. The Cyclopedia (bestiary, prey,
-- charms) looks creatures up by race id, so each custom monster with a raceId on the server needs an
-- entry here with the same id, name and outfit.
KILLEROTS_RACES = {
    { raceId = 9001, name = "cogcrawler", lookType = 3001 },
    { raceId = 9002, name = "rust hound", lookType = 3002 },
    { raceId = 9003, name = "boiler brute", lookType = 3003 },
    { raceId = 9004, name = "galvanic sentinel", lookType = 3004 },
    { raceId = 9005, name = "forge colossus", lookType = 3005 },
}

for _, race in ipairs(KILLEROTS_RACES) do
    g_things.addCustomRace(race.raceId, race.name, race.lookType, race.head or 0, race.body or 0,
        race.legs or 0, race.feet or 0, race.addons or 0, race.boss or false)
end
