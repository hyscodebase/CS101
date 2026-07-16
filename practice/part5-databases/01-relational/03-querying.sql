-- Basic projection, filtering, ordering, and limiting.
SELECT student_id, name, email
FROM students
WHERE department_id = 1
ORDER BY name
LIMIT 3;

-- % means any string and _ means exactly one character.
SELECT name
FROM students
WHERE name LIKE 'G%';

-- Groups are formed after WHERE. HAVING filters the aggregate groups.
SELECT course_id,
       COUNT(*) AS learner_count,
       ROUND(AVG(score), 1) AS average_score,
       MAX(score) AS best_score
FROM enrollments
WHERE score IS NOT NULL
GROUP BY course_id
HAVING AVG(score) >= 85
ORDER BY average_score DESC;

-- A subquery can produce the comparison value used by the outer query.
SELECT student_id, course_id, score
FROM enrollments
WHERE score > (SELECT AVG(score) FROM enrollments)
ORDER BY score DESC;
