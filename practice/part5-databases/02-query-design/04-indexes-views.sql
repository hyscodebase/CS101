-- A composite index is useful when queries start with course_id and also use score.
CREATE INDEX idx_enrollments_course_score
ON enrollments(course_id, score DESC);

CREATE INDEX idx_students_department_name
ON students(department_id, name);

-- A normal view stores the SELECT definition, not a separate copy of every result row.
CREATE VIEW course_summary AS
SELECT c.course_id,
       c.title AS course_title,
       COUNT(e.student_id) AS learner_count,
       ROUND(AVG(e.score), 1) AS average_score
FROM courses AS c
LEFT JOIN enrollments AS e ON e.course_id = c.course_id
GROUP BY c.course_id, c.title;
