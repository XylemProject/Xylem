<?php
// xylem:job xylem:math.log2_safe
// xylem:function log2_safe_php

// math.log2.
function log2_safe_php_log2($x)
{
    return log((float)$x, 2);
}

function log2_safe_php($x)
{
    if (!is_finite($x) || $x <= 0) {
        return null;
    }
    return log2_safe_php_log2($x);
}
