local mType = Game.createMonsterType("Cogcrawler")
local monster = {}

monster.description = "a cogcrawler"
monster.experience = 230
monster.outfit = {
	lookType = 3001,
	lookHead = 0,
	lookBody = 0,
	lookLegs = 0,
	lookFeet = 0,
	lookAddons = 0,
	lookMount = 0,
}

monster.health = 380
monster.maxHealth = 380
monster.race = "venom"
monster.corpse = 60001
monster.speed = 110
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
	canPushCreatures = false,
	staticAttackChance = 90,
	targetDistance = 1,
	runHealth = 0,
	healthHidden = false,
	isBlockable = false,
	canWalkOnEnergy = true,
	canWalkOnFire = true,
	canWalkOnPoison = true,
}

monster.light = {
	level = 0,
	color = 0,
}

monster.voices = {
	interval = 5000,
	chance = 10,
	{ text = "*tick tick tick*", yell = false },
	{ text = "*click-clack*", yell = false },
	{ text = "*whirrr*", yell = false },
}

monster.loot = {
	{ id = 3031, chance = 75000, maxCount = 90 }, -- gold coin
	{ id = 953, chance = 3000, maxCount = 3 }, -- nail
	{ id = 8775, chance = 3000 }, -- gear wheel
	{ id = 5880, chance = 500 }, -- iron ore
	{ id = 266, chance = 4900 }, -- health potion
	{ id = 268, chance = 4900 }, -- mana potion
	{ id = 3091, chance = 300 }, -- sword ring
}

monster.attacks = {
	{ name = "melee", interval = 2000, chance = 100, minDamage = 0, maxDamage = -70 },
	{ name = "combat", interval = 2000, chance = 15, type = COMBAT_PHYSICALDAMAGE, minDamage = 0, maxDamage = -55, range = 5, shootEffect = CONST_ANI_SMALLSTONE, target = false },
	{ name = "combat", interval = 2000, chance = 12, type = COMBAT_ENERGYDAMAGE, minDamage = -30, maxDamage = -70, radius = 2, effect = CONST_ME_ENERGYHIT, target = false },
}

monster.defenses = {
	defense = 25,
	armor = 20,
	mitigation = 0.6,
	{ name = "speed", interval = 2000, chance = 12, speedChange = 180, effect = CONST_ME_MAGIC_RED, target = false, duration = 3000 },
}

monster.elements = {
	{ type = COMBAT_PHYSICALDAMAGE, percent = 5 },
	{ type = COMBAT_ENERGYDAMAGE, percent = -10 },
	{ type = COMBAT_EARTHDAMAGE, percent = 50 },
	{ type = COMBAT_FIREDAMAGE, percent = 5 },
	{ type = COMBAT_LIFEDRAIN, percent = 0 },
	{ type = COMBAT_MANADRAIN, percent = 0 },
	{ type = COMBAT_DROWNDAMAGE, percent = 0 },
	{ type = COMBAT_ICEDAMAGE, percent = 5 },
	{ type = COMBAT_HOLYDAMAGE, percent = 30 },
	{ type = COMBAT_DEATHDAMAGE, percent = 0 },
}

monster.immunities = {
	{ type = "paralyze", condition = true },
	{ type = "outfit", condition = false },
	{ type = "invisible", condition = true },
	{ type = "bleed", condition = true },
}

mType:register(monster)
