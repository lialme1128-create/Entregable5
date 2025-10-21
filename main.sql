CREATE TABLE `estudiante`(
    `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `nombre` VARCHAR(255) NOT NULL,
    `edad` INT NOT NULL,
    `ciudad` VARCHAR(255) NOT NULL
);

INSERT INTO estudiante (nombre,edad,ciudad) VALUES 
    ('Juan',25,'Valledupar'),
    ('Maria',19,'Cali'),
    ('Carlos',22,'Santa Marta'),
    ('Patricia',28,'Valledupar'),
    ('Luis',15,'Pueblo Bello');

SELECT * FROM estudiante;

SELECT * FROM estudiante
WHERE LOWER (ciudad)='Valledupar';

SELECT * FROM estudiante
WHERE edad>20;

SELECT ciudad, COUNT(*) AS total
FROM estudiante
GROUP BY ciudad;



