

-- ----------------------------------------------------
-- CREATE NEW DATABASE
-- ----------------------------------------------------
CREATE DATABASE todo_app;
USE todo_app;

-- ----------------------------------------------------
-- USERS TABLE
-- ----------------------------------------------------
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,      -- (plain text for now, hashing later)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ----------------------------------------------------
-- TODOS TABLE
-- ----------------------------------------------------
CREATE TABLE todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    task VARCHAR(255) NOT NULL,
    status ENUM('Pending', 'Completed') DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    due_date DATETIME NULL,

    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ----------------------------------------------------
-- SAMPLE USERS
-- ----------------------------------------------------
INSERT INTO users (username, password) VALUES
('rahul', '1234'),
('testuser', 'password'),
('lucifer', '0000');

-- ----------------------------------------------------
-- SAMPLE TASKS
-- ----------------------------------------------------
INSERT INTO todos (user_id, task, status, due_date) VALUES
(1, 'Complete Python Project', 'Pending', '2025-12-01 18:00:00'),
(1, 'Go to Gym', 'Completed', '2025-11-27 07:00:00'),
(2, 'Buy groceries', 'Pending', '2025-11-30 10:00:00'),
(3, 'Play Genshin Impact', 'Pending', '2025-12-05 20:00:00');
