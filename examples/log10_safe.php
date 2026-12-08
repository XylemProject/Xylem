<?php
// xylem:job xylem:math.log10_safe
// xylem:function log10_safe_php

function log10_safe_php($x)
{
    if (!is_finite($x) || $x <= 0) {
        return null;
    }
    return log10($x);
}
