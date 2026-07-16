-- INNER JOIN keeps only relationships with matching rows on both sides.
SELECT s.name AS student_name, c.title AS course_title, e.score
FROM enrollments AS e
INNER JOIN students AS s ON s.student_id = e.student_id
INNER JOIN courses AS c ON c.course_id = e.course_id
ORDER BY e.score DESC;

-- LEFT JOIN keeps every course, even a course with no enrollment.
SELECT c.title, s.name, e.score
FROM courses AS c
LEFT JOIN enrollments AS e ON e.course_id = c.course_id
LEFT JOIN students AS s ON s.student_id = e.student_id
ORDER BY c.title, s.name;

-- SQLite has no RIGHT JOIN in older versions. Reverse table order and use LEFT JOIN.
SELECT d.name AS department, s.name AS student
FROM departments AS d
LEFT JOIN students AS s ON s.department_id = d.department_id
ORDER BY d.name, s.name;
