<?php
// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_php

function chebyshev_php($x1, $y1, $x2, $y2)
{
    $p = abs($x2 - $x1);
    $q = abs($y2 - $y1);
    return $q > $p ? $q : $p;
}
