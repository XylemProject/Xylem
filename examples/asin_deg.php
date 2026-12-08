<?php
// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_php

function asin_deg_php($x)
{
    if ($x < -1 || $x > 1) {
        return null;
    }
    return asin($x) * (180.0 / M_PI);
}
