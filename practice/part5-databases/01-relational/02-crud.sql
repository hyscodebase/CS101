-- CREATE: insert one entity and one relationship.
INSERT INTO students(student_id, name, email, department_id)
VALUES (5, 'Margaret', 'margaret@example.test', 1);

INSERT INTO enrollments(student_id, course_id, score)
VALUES (5, 20, 93);

-- UPDATE: WHERE chooses the rows. Without it every enrollment would change.
UPDATE enrollments
SET score = score + 2
WHERE student_id = 2 AND course_id = 30;

-- DELETE one relationship, not the student or course entity.
DELETE FROM enrollments
WHERE student_id = 4 AND course_id = 20;

-- READ examples are in 03-querying.sql.
