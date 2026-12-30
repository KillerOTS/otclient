local mType = Game.createMonsterType("Rust Hound")
local monster = {}

monster.description = "a rust hound"
monster.experience = 1680
monster.outfit = {
	lookType = 3002,
	lookHead = 0,
	lookBody = 0,
	lookLegs = 0,
	lookFeet = 0,
	lookAddons = 0,
	lookMount = 0,
}

monster.health = 2150
monster.maxHealth = 2150
monster.race = "venom"
monster.corpse = 60002
monster.speed = 150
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
	targetDistance = 1,
	runHealth = 0,
	healthHidden = false,
	isBlockable = false,
	canWalkOnEnergy = true,
	canWalkOnFire = true,
	canWalkOnPoison = true,
}

monster.light = {
	level = 3,
	color = 180,
}

monster.voices = {
	interval = 5000,
	chance = 10,
	{ text = "*grrrind*", yell = false },
	{ text = "*screech*", yell = false },
	{ text = "Krrr-krrr!", yell = false },
}

monster.loot = {
	{ id = 3031, chance = 100000, maxCount = 200 }, -- gold coin
	{ id = 3035, chance = 45000, maxCount = 2 }, -- platinum coin
	{ id = 953, chance = 3000, maxCount = 3 }, -- nail
	{ id = 9016, chance = 5000 }, -- flask of rust remover
	{ id = 21193, chance = 10000 }, -- metal jaw
	{ id = 236, chance = 9000, maxCount = 2 }, -- strong health potion
	{ id = 237, chance = 8000, maxCount = 2 }, -- strong mana potion
	{ id = 3027, chance = 1600 }, -- black pearl
	{ id = 21755, chance = 1950 }, -- bronze gear wheel
	{ id = 21170, chance = 2000 }, -- gearwheel chain
	{ id = 8896, chance = 2500 }, -- slightly rusted armor
	{ id = 8899, chance = 2000 }, -- slightly rusted legs
}

monster.attacks = {
	{ name = "melee", interval = 2000, chance = 100, skill = 95, attack = 50 },
	{ name = "condition", type = CONDITION_BLEEDING, interval = 2000, chance = 12, minDamage = -100, maxDamage = -200, range = 1, effect = CONST_ME_DRAWBLOOD, target = true },
	{ name = "combat", interval = 2000, chance = 14, type = COMBAT_FIREDAMAGE, minDamage = -100, maxDamage = -210, length = 4, spread = 2, effect = CONST_ME_HITBYFIRE, target = false },
}

monster.defenses = {
	defense = 38,
	armor = 38,
	mitigation = 1.3,
	{ name = "speed", interval = 2000, chance = 15, speedChange = 420, effect = CONST_ME_MAGIC_RED, target = false, duration = 5000 },
}

monster.elements = {
	{ type = COMBAT_PHYSICALDAMAGE, percent = 0 },
	{ type = COMBAT_ENERGYDAMAGE, percent = -5 },
	{ type = COMBAT_EARTHDAMAGE, percent = 30 },
	{ type = COMBAT_FIREDAMAGE, percent = 40 },
	{ type = COMBAT_LIFEDRAIN, percent = 0 },
	{ type = COMBAT_MANADRAIN, percent = 0 },
	{ type = COMBAT_DROWNDAMAGE, percent = 0 },
	{ type = COMBAT_ICEDAMAGE, percent = -5 },
	{ type = COMBAT_HOLYDAMAGE, percent = 20 },
	{ type = COMBAT_DEATHDAMAGE, percent = 10 },
}

monster.immunities = {
	{ type = "paralyze", condition = true },
	{ type = "outfit", condition = false },
	{ type = "invisible", condition = true },
	{ type = "bleed", condition = true },
}

mType:register(monster)
