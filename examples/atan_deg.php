<?php
// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_php

function atan_deg_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    return atan($x) * (180.0 / M_PI);
}
