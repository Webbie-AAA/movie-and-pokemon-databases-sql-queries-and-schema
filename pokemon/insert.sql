-- Any custom INSERT statements for the pokemon table

INSERT INTO pokemon
    (pokemon_name, pokemon_height, pokemon_weight, pokemon_description)
VALUES
    ('Kabuto', 500, 11500, 'It is thought to have inhabited beaches 300 million years ago.'),
    ('Machop', 800, 19500, 'A superpower Pokemon that trains constantly and can lift heavy objects with ease.'),
    ('Abra', 900, 19500, 'A psychic Pokemon that spends most of its time sleeping and can teleport away from danger.'),
    ('Squirtle', 500, 9000, 'A small turtle Pokemon that sprays water from its mouth and hides in its shell for protection'),
    ('Ekans', 2000, 6900, 'A snake Pokemon that sneaks up on prey silently and attacks with poison');

INSERT INTO pokemon_type
    (type_name)
VALUES
    ('rock'),
     ('bug'),
     ('fighting'),
     ('psychic'),
     ('water'),
     ('poison');

INSERT INTO type_assignment
    (pokemon_id, type_id)
VALUES
    (1, 1),
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 6);

UPDATE pokemon
SET pokemon_weight = 50
WHERE pokemon_name = 'Kabuto';


DELETE FROM type_assignment
WHERE pokemon_id = 2;
DELETE FROM pokemon
WHERE pokemon_name = 'Machop';
DELETE FROM pokemon_type
WHERE type_name = 'fighting';

UPDATE type_assignment
SET type_id = 5
WHERE type_id = 2;

DELETE FROM pokemon_type
WHERE type_name = 'bug';