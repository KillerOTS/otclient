local mType = Game.createMonsterType("Forge Colossus")
local monster = {}

monster.description = "a forge colossus"
monster.experience = 2350
monster.outfit = {
	lookType = 3005,
	lookHead = 0,
	lookBody = 0,
	lookLegs = 0,
	lookFeet = 0,
	lookAddons = 0,
	lookMount = 0,
}

monster.health = 4400
monster.maxHealth = 4400
monster.race = "venom"
monster.corpse = 60005
monster.speed = 140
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
	{ text = "THE FORGE BURNS!", yell = false },
	{ text = "*CLANG*", yell = false },
	{ text = "You will be reforged.", yell = false },
	{ text = "*rumble*", yell = false },
}

monster.loot = {
	{ id = 3031, chance = 75000, maxCount = 170 }, -- gold coin
	{ id = 3035, chance = 50000, maxCount = 3 }, -- platinum coin
	{ id = 953, chance = 5000, maxCount = 5 }, -- nail
	{ id = 5880, chance = 2000 }, -- iron ore
	{ id = 21167, chance = 1200 }, -- heat core
	{ id = 7643, chance = 10000 }, -- ultimate health potion
	{ id = 238, chance = 8800 }, -- great mana potion
	{ id = 3279, chance = 4000 }, -- war hammer
	{ id = 3410, chance = 6000 }, -- plate shield
	{ id = 3413, chance = 5000 }, -- battle shield
	{ id = 3097, chance = 1200 }, -- dwarven ring
	{ id = 3093, chance = 800 }, -- club ring
	{ id = 7439, chance = 900 }, -- berserk potion
	{ id = 3554, chance = 600 }, -- steel boots
	{ id = 8895, chance = 260 }, -- rusted armor
	{ id = 7422, chance = 120 }, -- jade hammer
}

monster.attacks = {
	{ name = "melee", interval = 2000, chance = 100, minDamage = 0, maxDamage = -520 },
	{ name = "combat", interval = 2000, chance = 14, type = COMBAT_PHYSICALDAMAGE, minDamage = -150, maxDamage = -280, radius = 3, effect = CONST_ME_GROUNDSHAKER, target = false },
	{ name = "combat", interval = 2000, chance = 15, type = COMBAT_FIREDAMAGE, minDamage = -150, maxDamage = -230, range = 7, radius = 2, shootEffect = CONST_ANI_FIRE, effect = CONST_ME_FIREAREA, target = true },
	{ name = "war golem skill reducer", interval = 2000, chance = 10, target = false },
}

monster.defenses = {
	defense = 45,
	armor = 48,
	mitigation = 1.7,
	{ name = "combat", interval = 2000, chance = 13, type = COMBAT_HEALING, minDamage = 200, maxDamage = 250, effect = CONST_ME_MAGIC_BLUE, target = false },
}

monster.elements = {
	{ type = COMBAT_PHYSICALDAMAGE, percent = 15 },
	{ type = COMBAT_ENERGYDAMAGE, percent = 0 },
	{ type = COMBAT_EARTHDAMAGE, percent = 40 },
	{ type = COMBAT_FIREDAMAGE, percent = 70 },
	{ type = COMBAT_LIFEDRAIN, percent = 0 },
	{ type = COMBAT_MANADRAIN, percent = 0 },
	{ type = COMBAT_DROWNDAMAGE, percent = 0 },
	{ type = COMBAT_ICEDAMAGE, percent = -10 },
	{ type = COMBAT_HOLYDAMAGE, percent = 30 },
	{ type = COMBAT_DEATHDAMAGE, percent = 20 },
}

monster.immunities = {
	{ type = "paralyze", condition = true },
	{ type = "outfit", condition = false },
	{ type = "invisible", condition = true },
	{ type = "bleed", condition = true },
}

mType:register(monster)
