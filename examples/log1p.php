<?php
// xylem:job xylem:math.log1p
// xylem:function log1p_php

function log1p_php($x)
{
    if (!is_finite($x) || $x <= -1) {
        return null;
    }
    return log1p($x);
}
