local mType = Game.createMonsterType("Boiler Brute")
local monster = {}

monster.description = "a boiler brute"
monster.experience = 1840
monster.outfit = {
	lookType = 3003,
	lookHead = 0,
	lookBody = 0,
	lookLegs = 0,
	lookFeet = 0,
	lookAddons = 0,
	lookMount = 0,
}

monster.health = 2850
monster.maxHealth = 2850
monster.race = "venom"
monster.corpse = 60003
monster.speed = 120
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
	{ text = "*hissss*", yell = false },
	{ text = "*clank* *clank*", yell = false },
	{ text = "Pressure... rising!", yell = false },
	{ text = "*slosh*", yell = false },
}

monster.loot = {
	{ id = 3031, chance = 100000, maxCount = 200 }, -- gold coin
	{ id = 3035, chance = 40000, maxCount = 3 }, -- platinum coin
	{ id = 21167, chance = 1500 }, -- heat core
	{ id = 21103, chance = 2800 }, -- glooth injection tube
	{ id = 21755, chance = 1470 }, -- bronze gear wheel
	{ id = 21170, chance = 1700 }, -- gearwheel chain
	{ id = 7643, chance = 4000 }, -- ultimate health potion
	{ id = 238, chance = 7000 }, -- great mana potion
	{ id = 9057, chance = 6000, maxCount = 3 }, -- small topaz
	{ id = 3032, chance = 3000, maxCount = 3 }, -- small emerald
	{ id = 3037, chance = 700 }, -- yellow gem
	{ id = 21169, chance = 900 }, -- metal spats
	{ id = 3554, chance = 300 }, -- steel boots
}

monster.attacks = {
	{ name = "melee", interval = 2000, chance = 100, skill = 72, attack = 55 },
	{ name = "combat", interval = 2000, chance = 16, type = COMBAT_FIREDAMAGE, minDamage = -125, maxDamage = -245, length = 5, spread = 3, effect = CONST_ME_HITBYFIRE, target = false },
	{ name = "combat", interval = 2000, chance = 13, type = COMBAT_FIREDAMAGE, minDamage = -100, maxDamage = -190, radius = 3, effect = CONST_ME_SMOKE, target = false },
	{ name = "walker skill reducer", interval = 2000, chance = 8, target = false },
}

monster.defenses = {
	defense = 45,
	armor = 45,
	mitigation = 1.5,
	{ name = "combat", interval = 2000, chance = 15, type = COMBAT_HEALING, minDamage = 150, maxDamage = 230, effect = CONST_ME_MAGIC_BLUE, target = false },
}

monster.elements = {
	{ type = COMBAT_PHYSICALDAMAGE, percent = 10 },
	{ type = COMBAT_ENERGYDAMAGE, percent = -5 },
	{ type = COMBAT_EARTHDAMAGE, percent = 60 },
	{ type = COMBAT_FIREDAMAGE, percent = 60 },
	{ type = COMBAT_LIFEDRAIN, percent = 0 },
	{ type = COMBAT_MANADRAIN, percent = 0 },
	{ type = COMBAT_DROWNDAMAGE, percent = 0 },
	{ type = COMBAT_ICEDAMAGE, percent = -10 },
	{ type = COMBAT_HOLYDAMAGE, percent = 25 },
	{ type = COMBAT_DEATHDAMAGE, percent = 20 },
}

monster.immunities = {
	{ type = "paralyze", condition = true },
	{ type = "outfit", condition = false },
	{ type = "invisible", condition = true },
	{ type = "bleed", condition = true },
}

mType:register(monster)
