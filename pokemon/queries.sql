Queries related to your pokemon database
SELECT * FROM pokemon LIMIT 1;
SELECT pokemon_name, pokemon_height FROM pokemon LIMIT 1;

SELECT * FROM pokemon_type LIMIT 5;
SELECT * FROM type_assignment LIMIt 5; 

SELECT pokemon_name, pokemon_height FROM pokemon ORDER BY pokemon_height ASC LIMIT 1;
-- shortest pokemon is Joltik
SELECT pokemon_name, pokemon_height FROM pokemon ORDER BY pokemon_height DESC LIMIT 1;
-- Tallest pokemon is Wailord

SELECT pokemon_name, pokemon_weight FROM pokemon ORDER BY pokemon_weight DESC LIMIT 1;
-- Heaviest pokemon is Grouden

SELECT pokemon_name, pokemon_height, pokemon_weight
FROM pokemon
WHERE pokemon_height > 100 
AND pokemon_weight < 10000;

SELECT pokemon_name, pokemon_height 
FROM pokemon
WHERE pokemon_height = 100
OR pokemon_height = 200
LIMIT 5;

SELECT pokemon_name, pokemon_weight
FROM pokemon
WHERE pokemon_weight 
BETWEEN 10 AND 500;

SELECT pokemon_name, pokemon_height 
FROM pokemon
WHERE pokemon_name 
IN ('Machop', 'Machoke', 'Machamp');

SELECT pokemon_name
FROM pokemon
WHERE pokemon_name LIKE 'Cha%';

SELECT pokemon_name
FROM pokemon
WHERE pokemon_name LIKE '%saur';

SELECT type_assignment_id, type_name
FROM  type_assignment as ta
INNER JOIN pokemon_type as pt
ON ta.type_id = pt.type_id
LIMIT 3;

SELECT type_assignment_id, pokemon_name, type_name
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
LIMIT 5;

SELECT type_assignment_id, pokemon_name, type_name
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
WHERE pt.type_name ILIKE 'fire'
LIMIT 5;

SELECT type_assignment_id, pokemon_name, type_name
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
WHERE pt.type_name ILIKE 'grass'
ORDER BY p.pokemon_name ASC
LIMIT 5;

SELECT pokemon_name, type_name, pokemon_weight
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
WHERE pt.type_name ILIKE 'ghost'
ORDER BY p.pokemon_weight DESC
LIMIT 1;
-- Answer is Giratina @ 750000

SELECT type_name, pokemon_weight
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
ORDER BY p.pokemon_weight DESC
LIMIT 1;

-- Answer is Ground at 950000

SELECT pokemon_name, type_name, pokemon_description
FROM type_assignment AS ta
INNER JOIN pokemon AS p
ON ta.pokemon_id = p.pokemon_id
INNER JOIN pokemon_type AS pt
ON ta.type_id = pt.type_id
WHERE pt.type_name ILIKE 'fighting'
AND p.pokemon_description LIKE '%punch%';
