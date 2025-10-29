-- ============================================
-- BASE DE DATOS: mvc_usuarios
-- Autor: (Tu nombre)
-- Fecha: (fecha actual)
-- Descripción:
--   Base de datos para el proyecto Flask (MVC)
--   CRUD de usuarios
-- ============================================

-- 1️⃣ Crear la base de datos (si no existe)
CREATE DATABASE IF NOT EXISTS mvc_usuarios
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- 2️⃣ Seleccionar la base
USE mvc_usuarios;

-- 3️⃣ Crear tabla USUARIOS
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,              -- Identificador único
    nombre VARCHAR(100) NOT NULL,                   -- Nombre del usuario
    email VARCHAR(150) NOT NULL UNIQUE,             -- Correo electrónico
    edad INT,                                       -- Edad del usuario
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP   -- Fecha de registro automática
);

-- 4️⃣ Insertar datos de ejemplo (para pruebas)
INSERT INTO usuarios (nombre, email, edad) VALUES
('María López', 'maria.lopez@example.com', 25),
('Juan Pérez', 'juan.perez@example.com', 30),
('Lucía Torres', 'lucia.torres@example.com', 22),
('Carlos Díaz', 'carlos.diaz@example.com', 28);

-- 5️⃣ Consultas de verificación
SELECT * FROM usuarios;
