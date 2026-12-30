local mType = Game.createMonsterType("Galvanic Sentinel")
local monster = {}

monster.description = "a galvanic sentinel"
monster.experience = 1300
monster.outfit = {
	lookType = 3004,
	lookHead = 0,
	lookBody = 0,
	lookLegs = 0,
	lookFeet = 0,
	lookAddons = 0,
	lookMount = 0,
}

monster.health = 2050
monster.maxHealth = 2050
monster.race = "venom"
monster.corpse = 60004
monster.speed = 115
monster.manaCost = 0

monster.changeTarget = {
	interval = 4000,
	chance = 10,
}

monster.strategiesTarget = {
	nearest = 70,
	health = 10,
	damage = 10,
	random = 10,
}

monster.flags = {
	summonable = false,
	attackable = true,
	hostile = true,
	convinceable = false,
	pushable = false,
	rewardBoss = false,
	illusionable = false,
	canPushItems = true,
	canPushCreatures = true,
	staticAttackChance = 90,
	targetDistance = 4,
	runHealth = 0,
	healthHidden = false,
	isBlockable = false,
	canWalkOnEnergy = true,
	canWalkOnFire = true,
	canWalkOnPoison = true,
}

monster.light = {
	level = 3,
	color = 35,
}

monster.voices = {
	interval = 5000,
	chance = 10,
	{ text = "Bzzzt!", yell = false },
	{ text = "*hummm*", yell = false },
	{ text = "INTRUDER DETECTED.", yell = false },
	{ text = "*crackle*", yell = false },
}

monster.loot = {
	{ id = 3031, chance = 100000, maxCount = 200 }, -- gold coin
	{ id = 3035, chance = 43000, maxCount = 2 }, -- platinum coin
	{ id = 236, chance = 9700, maxCount = 2 }, -- strong health potion
	{ id = 237, chance = 9700, maxCount = 2 }, -- strong mana potion
	{ id = 3051, chance = 2200 }, -- energy ring
	{ id = 3052, chance = 750 }, -- life ring
	{ id = 9057, chance = 5000, maxCount = 3 }, -- small topaz
	{ id = 21755, chance = 1490 }, -- bronze gear wheel
	{ id = 10310, chance = 2200 }, -- shiny stone
	{ id = 21168, chance = 900 }, -- alloy legs
	{ id = 8895, chance = 300 }, -- rusted armor
}

monster.attacks = {
	{ name = "melee", interval = 2000, chance = 100, skill = 60, attack = 45 },
	{ name = "combat", interval = 2000, chance = 25, type = COMBAT_ENERGYDAMAGE, minDamage = -110, maxDamage = -220, range = 7, shootEffect = CONST_ANI_ENERGY, effect = CONST_ME_ENERGYHIT, target = true },
	{ name = "energy chain", interval = 2000, chance = 12, minDamage = -100, maxDamage = -200, range = 3, target = true },
	{ name = "combat", interval = 2000, chance = 10, type = COMBAT_ENERGYDAMAGE, minDamage = -110, maxDamage = -200, range = 7, radius = 3, shootEffect = CONST_ANI_ENERGYBALL, effect = CONST_ME_PURPLEENERGY, target = true },
	{ name = "war golem electrify", interval = 2000, chance = 9, range = 7, target = false },
}

monster.defenses = {
	defense = 40,
	armor = 50,
	mitigation = 1.4,
}

monster.elements = {
	{ type = COMBAT_PHYSICALDAMAGE, percent = -5 },
	{ type = COMBAT_ENERGYDAMAGE, percent = 80 },
	{ type = COMBAT_EARTHDAMAGE, percent = -10 },
	{ type = COMBAT_FIREDAMAGE, percent = 5 },
	{ type = COMBAT_LIFEDRAIN, percent = 0 },
	{ type = COMBAT_MANADRAIN, percent = 0 },
	{ type = COMBAT_DROWNDAMAGE, percent = 0 },
	{ type = COMBAT_ICEDAMAGE, percent = 5 },
	{ type = COMBAT_HOLYDAMAGE, percent = 0 },
	{ type = COMBAT_DEATHDAMAGE, percent = 30 },
}

monster.immunities = {
	{ type = "paralyze", condition = true },
	{ type = "outfit", condition = false },
	{ type = "invisible", condition = true },
	{ type = "bleed", condition = true },
}

mType:register(monster)
