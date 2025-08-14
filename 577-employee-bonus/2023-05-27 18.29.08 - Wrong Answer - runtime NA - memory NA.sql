SELECT e.name ,b.bonus from
        Employee e LEFT JOIN Bonus b 
            USING(empId)