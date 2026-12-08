<?php
// xylem:job xylem:math.log_safe
// xylem:function log_safe_php

function log_safe_php($x)
{
    if (!is_finite($x) || $x <= 0) {
        return null;
    }
    return log($x);
}
