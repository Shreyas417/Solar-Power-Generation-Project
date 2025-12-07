create database Solar_db;
use Solar_db;

describe gpvsfaults;
select * from gpvsfaults;

SELECT AVG(Time),AVG(Ipv),AVG(Vpv),AVG(Vdc),AVG(ia),AVG(ib),AVG(ic),AVG(va),AVG(vb),AVG(vc),AVG(Iabc),AVG(`If`),AVG(Vabc),AVG(Vf)
FROM gpvsfaults;

SELECT Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf
FROM (
SELECT Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf, ROW_NUMBER() OVER (ORDER BY Time) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvsfaults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;


SELECT Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf
FROM (
SELECT Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf, COUNT(*) AS frequency
FROM gpvsfaults
GROUP BY Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf
ORDER BY frequency DESC
LIMIT 1
) AS subquery; 


SELECT STDDEV(Ipv),STDDEV(Vdc),STDDEV(ia),STDDEV(ib),STDDEV(ic),STDDEV(va),STDDEV(vb),STDDEV(vc),STDDEV(Iabc),STDDEV(`If`),STDDEV(Vabc),STDDEV(Vf) 
FROM gpvsfaults;

SELECT VARIANCE(Ipv),VARIANCE(Vdc),VARIANCE(ia),VARIANCE(ib),VARIANCE(ic),VARIANCE(va),VARIANCE(vb),VARIANCE(vc),VARIANCE(Iabc),VARIANCE(`If`),VARIANCE(Vabc),VARIANCE(Vf) 
FROM gpvsfaults;

SELECT Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf, COUNT(*) 
FROM gpvsfaults
GROUP BY Time,Ipv,Vpv,Vdc,ia,ib,ic,va,vb,vc,Iabc,`If`,Vabc,Vf
HAVING COUNT(*) > 1;


SELECT
(
SUM(POWER(Ipv- (SELECT AVG(Ipv) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(Vpv- (SELECT AVG(Vpv) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(Vdc- (SELECT AVG(Vdc) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(ia- (SELECT AVG(ia) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;


SELECT
(
SUM(POWER(ib- (SELECT AVG(ib) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;


SELECT
(
SUM(POWER(ic- (SELECT AVG(ic) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;


SELECT
(
SUM(POWER(va- (SELECT AVG(va) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(vc- (SELECT AVG(vc) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(Iabc- (SELECT AVG(Iabc) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(Vabc- (SELECT AVG(Vabc) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
SUM(POWER(Vf- (SELECT AVG(Vf) FROM gpvsfaults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvsfaults), 3))
) AS skewness
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Ipv- (SELECT AVG(Ipv) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Vpv- (SELECT AVG(Vpv) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Vdc- (SELECT AVG(Vdc) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(ia- (SELECT AVG(ia) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(ib- (SELECT AVG(ib) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(ic- (SELECT AVG(ic) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(va- (SELECT AVG(va) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(vb- (SELECT AVG(vb) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(vb) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(vc- (SELECT AVG(vc) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Iabc- (SELECT AVG(Iabc) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Vabc- (SELECT AVG(Vabc) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

SELECT
(
(SUM(POWER(Vf- (SELECT AVG(Vf) FROM gpvsfaults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvsfaults), 4))) - 3
) AS kurtosis
FROM gpvsfaults;

-- Check for missing values
SELECT 
    COUNT(*) AS total_rows,
    SUM(IFNULL(Ipv, 0) IS NULL) AS missing_ipv,
    SUM(IFNULL(Vpv, 0) IS NULL) AS missing_vpv,
    SUM(IFNULL(Vdc, 0) IS NULL) AS missing_vdc,
    SUM(IFNULL(ia, 0) IS NULL) AS missing_ia,
    SUM(IFNULL(ib, 0) IS NULL) AS missing_ib,
    SUM(IFNULL(ic, 0) IS NULL) AS missing_ic,
    SUM(IFNULL(va, 0) IS NULL) AS missing_va,
    SUM(IFNULL(vb, 0) IS NULL) AS missing_vb,
    SUM(IFNULL(vc, 0) IS NULL) AS missing_vc,
    SUM(IFNULL(Iabc, 0) IS NULL) AS missing_iabc,
    SUM(IFNULL(Vabc, 0) IS NULL) AS missing_vabc,
    SUM(IFNULL(Vf, 0) IS NULL) AS missing_vf,
    SUM(IFNULL(`Defective_Non_Defective`, 0) IS NULL) AS missing_defective_non_defective
FROM gpvsfaults;

-- Check for duplicates in each column
SELECT
    'Ipv' AS column_name,
    Ipv AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Ipv
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Vpv' AS column_name,
    Vpv AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Vpv
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Vdc' AS column_name,
    Vdc AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Vdc
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'ia' AS column_name,
    ia AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY ia
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'ib' AS column_name,
    ib AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY ib
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'ic' AS column_name,
    ic AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY ic
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'va' AS column_name,
    va AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY va
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'vb' AS column_name,
    vb AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY vb
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'vc' AS column_name,
    vc AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY vc
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Iabc' AS column_name,
    Iabc AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Iabc
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'If' AS column_name,
    `If` AS duplicate_value, -- Escape the column name with backticks
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY `If` -- Escape the column name with backticks
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Vabc' AS column_name,
    Vabc AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Vabc
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Vf' AS column_name,
    Vf AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY Vf
HAVING COUNT(*) > 1
UNION ALL
SELECT
    'Defective_Non_Defective' AS column_name,
    `Defective_Non_Defective` AS duplicate_value,
    COUNT(*) AS count_duplicates
FROM gpvsfaults
GROUP BY `Defective_Non_Defective`
HAVING COUNT(*) > 1;

-- Calculate mean and standard deviation for all numerical columns
SELECT 
    AVG(Ipv) AS mean_ipv,
    STDDEV(Ipv) AS stddev_ipv,
    AVG(Vpv) AS mean_vpv,
    STDDEV(Vpv) AS stddev_vpv,
    AVG(Vdc) AS mean_vdc,
    STDDEV(Vdc) AS stddev_vdc,
    AVG(ia) AS mean_ia,
    STDDEV(ia) AS stddev_ia,
    AVG(ib) AS mean_ib,
    STDDEV(ib) AS stddev_ib,
    AVG(ic) AS mean_ic,
    STDDEV(ic) AS stddev_ic,
    AVG(va) AS mean_va,
    STDDEV(va) AS stddev_va,
    AVG(vb) AS mean_vb,
    STDDEV(vb) AS stddev_vb,
    AVG(vc) AS mean_vc,
    STDDEV(vc) AS stddev_vc,
    AVG(Iabc) AS mean_iabc,
    STDDEV(Iabc) AS stddev_iabc,
    AVG(`If`) AS mean_if,
    STDDEV(`If`) AS stddev_if,
    AVG(Vabc) AS mean_vabc,
    STDDEV(Vabc) AS stddev_vabc,
    AVG(Vf) AS mean_vf,
    STDDEV(Vf) AS stddev_vf
FROM 
   gpvsfaults;

-- Calculate z-score for all numerical columns
SELECT 
    *,
    (Ipv - (SELECT AVG(Ipv) FROM gpvsfaults) / (SELECT STDDEV(Ipv) FROM gpvsfaults)) AS z_score_ipv,
    (Vpv - (SELECT AVG(Vpv) FROM gpvsfaults) / (SELECT STDDEV(Vpv) FROM gpvsfaults)) AS z_score_vpv,
    (Vdc - (SELECT AVG(Vdc) FROM gpvsfaults) / (SELECT STDDEV(Vdc) FROM gpvsfaults)) AS z_score_vdc,
    (ia - (SELECT AVG(ia) FROM gpvsfaults) / (SELECT STDDEV(ia) FROM gpvsfaults)) AS z_score_ia,
    (ib - (SELECT AVG(ib) FROM gpvsfaults) / (SELECT STDDEV(ib) FROM gpvsfaults)) AS z_score_ib,
    (ic - (SELECT AVG(ic) FROM gpvsfaults) / (SELECT STDDEV(ic) FROM gpvsfaults)) AS z_score_ic,
    (va - (SELECT AVG(va) FROM gpvsfaults) / (SELECT STDDEV(va) FROM gpvsfaults)) AS z_score_va,
    (vb - (SELECT AVG(vb) FROM gpvsfaults) / (SELECT STDDEV(vb) FROM gpvsfaults)) AS z_score_vb,
    (vc - (SELECT AVG(vc) FROM gpvsfaults) / (SELECT STDDEV(vc) FROM gpvsfaults)) AS z_score_vc,
    (Iabc - (SELECT AVG(Iabc) FROM gpvsfaults) / (SELECT STDDEV(Iabc) FROM gpvsfaults)) AS z_score_iabc,
    (`If` - (SELECT AVG(`If`) FROM gpvsfaults) / (SELECT STDDEV(`If`) FROM gpvsfaults)) AS z_score_if,
    (Vabc - (SELECT AVG(Vabc) FROM gpvsfaults) / (SELECT STDDEV(Vabc) FROM gpvsfaults)) AS z_score_vabc,
    (Vf - (SELECT AVG(Vf) FROM gpvsfaults) / (SELECT STDDEV(Vf) FROM gpvsfaults)) AS z_score_vf
FROM 
    gpvsfaults;

-- Identify outliers based on z-score for all numerical columns
SELECT 
    *
FROM 
    gpvsfaults
WHERE 
    (Ipv - (SELECT AVG(Ipv) FROM gpvsfaults) / (SELECT STDDEV(Ipv) FROM gpvsfaults)) > 3 OR 
    (Ipv - (SELECT AVG(Ipv) FROM gpvsfaults) / (SELECT STDDEV(Ipv) FROM gpvsfaults)) < -3 OR
    (Vpv - (SELECT AVG(Vpv) FROM gpvsfaults) / (SELECT STDDEV(Vpv) FROM gpvsfaults)) > 3 OR 
    (Vpv - (SELECT AVG(Vpv) FROM gpvsfaults) / (SELECT STDDEV(Vpv) FROM gpvsfaults)) < -3 OR
    (Vdc - (SELECT AVG(Vdc) FROM gpvsfaults) / (SELECT STDDEV(Vdc) FROM gpvsfaults)) > 3 OR 
    (Vdc - (SELECT AVG(Vdc) FROM gpvsfaults) / (SELECT STDDEV(Vdc) FROM gpvsfaults)) < -3 OR
    (ia - (SELECT AVG(ia) FROM gpvsfaults) / (SELECT STDDEV(ia) FROM gpvsfaults)) > 3 OR 
    (ia - (SELECT AVG(ia) FROM gpvsfaults) / (SELECT STDDEV(ia) FROM gpvsfaults)) < -3 OR
    (ib - (SELECT AVG(ib) FROM gpvsfaults) / (SELECT STDDEV(ib) FROM gpvsfaults)) > 3 OR 
    (ib - (SELECT AVG(ib) FROM gpvsfaults) / (SELECT STDDEV(ib) FROM gpvsfaults)) < -3 OR
    (ic - (SELECT AVG(ic) FROM gpvsfaults) / (SELECT STDDEV(ic) FROM gpvsfaults)) > 3 OR 
    (ic - (SELECT AVG(ic) FROM gpvsfaults) / (SELECT STDDEV(ic) FROM gpvsfaults)) < -3 OR
    (va - (SELECT AVG(va) FROM gpvsfaults) / (SELECT STDDEV(va) FROM gpvsfaults)) > 3 OR 
    (va - (SELECT AVG(va) FROM gpvsfaults) / (SELECT STDDEV(va) FROM gpvsfaults)) < -3 OR
    (vb - (SELECT AVG(vb) FROM gpvsfaults) / (SELECT STDDEV(vb) FROM gpvsfaults)) > 3 OR 
    (vb - (SELECT AVG(vb) FROM gpvsfaults) / (SELECT STDDEV(vb) FROM gpvsfaults)) < -3 OR
    (vc - (SELECT AVG(vc) FROM gpvsfaults) / (SELECT STDDEV(vc) FROM gpvsfaults)) > 3 OR 
    (vc - (SELECT AVG(vc) FROM gpvsfaults) / (SELECT STDDEV(vc) FROM gpvsfaults)) < -3 OR
    (Iabc - (SELECT AVG(Iabc) FROM gpvsfaults) / (SELECT STDDEV(Iabc) FROM gpvsfaults)) > 3 OR 
    (Iabc - (SELECT AVG(Iabc) FROM gpvsfaults) / (SELECT STDDEV(Iabc) FROM gpvsfaults)) < -3 OR
    (`If` - (SELECT AVG(`If`) FROM gpvsfaults) / (SELECT STDDEV(`If`) FROM gpvsfaults)) > 3 OR 
    (`If` - (SELECT AVG(`If`) FROM gpvsfaults) / (SELECT STDDEV(`If`) FROM gpvsfaults)) < -3 OR
    (Vabc - (SELECT AVG(Vabc) FROM gpvsfaults) / (SELECT STDDEV(Vabc) FROM gpvsfaults)) > 3 OR 
    (Vabc - (SELECT AVG(Vabc) FROM gpvsfaults) / (SELECT STDDEV(Vabc) FROM gpvsfaults)) < -3 OR
    (Vf - (SELECT AVG(Vf) FROM gpvsfaults) / (SELECT STDDEV(Vf) FROM gpvsfaults)) > 3 OR 
    (Vf - (SELECT AVG(Vf) FROM gpvsfaults) / (SELECT STDDEV(Vf) FROM gpvsfaults)) < -3;
