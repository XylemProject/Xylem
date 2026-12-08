<?php
// xylem:job xylem:math.log2
// xylem:function log2_php

// math.log2.
function log2_php_log2($x)
{
    return log((float)$x, 2);
}

function log2_php($x)
{
    if ($x <= 0) {
        return null;
    }
    return log2_php_log2($x);
}
