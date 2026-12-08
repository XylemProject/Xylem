<?php
// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_php

function acos_deg_php($x)
{
    if ($x < -1 || $x > 1) {
        return null;
    }
    return acos($x) * (180.0 / M_PI);
}
