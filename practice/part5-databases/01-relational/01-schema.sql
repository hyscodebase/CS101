PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY,
    name          TEXT NOT NULL UNIQUE
);

CREATE TABLE students (
    student_id    INTEGER PRIMARY KEY,
    name          TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    department_id INTEGER,
    joined_on     TEXT NOT NULL DEFAULT CURRENT_DATE,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    title     TEXT NOT NULL UNIQUE,
    credits   INTEGER NOT NULL CHECK (credits BETWEEN 1 AND 6)
);

-- A student can take many courses and a course can have many students.
-- The pair itself is the identity of an enrollment.
CREATE TABLE enrollments (
    student_id INTEGER NOT NULL,
    course_id  INTEGER NOT NULL,
    score      INTEGER CHECK (score BETWEEN 0 AND 100),
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE RESTRICT
);

INSERT INTO departments(department_id, name) VALUES
    (1, 'Computer Science'),
    (2, 'Mathematics'),
    (3, 'Design');

INSERT INTO students(student_id, name, email, department_id) VALUES
    (1, 'Ada',   'ada@example.test',   1),
    (2, 'Linus', 'linus@example.test', 1),
    (3, 'Grace', 'grace@example.test', 2),
    (4, 'Edsger','edsger@example.test',1);

INSERT INTO courses(course_id, title, credits) VALUES
    (10, 'Computer Architecture', 3),
    (20, 'Operating Systems', 3),
    (30, 'Databases', 3);

INSERT INTO enrollments(student_id, course_id, score) VALUES
    (1, 10, 95),
    (1, 20, 91),
    (2, 10, 84),
    (2, 30, 78),
    (3, 30, 98),
    (4, 20, 88);
