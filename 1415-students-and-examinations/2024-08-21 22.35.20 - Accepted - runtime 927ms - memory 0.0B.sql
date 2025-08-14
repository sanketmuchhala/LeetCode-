# Write your MySQL query statement below
SELECT 
    stu.student_id, 
    stu.student_name, 
    sub.subject_name,
    COUNT(exams.subject_name) AS attended_exams
FROM 
    Students as stu 
JOIN 
    Subjects as sub
LEFT JOIN 
    Examinations as exams 
ON 
    stu.student_id = exams.student_id
AND 
    sub.subject_name = exams.subject_name
GROUP BY 
    stu.student_id, sub.subject_name
ORDER BY 
    student_id ASC, 
    subject_name ASC