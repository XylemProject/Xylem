<?php
// xylem:job xylem:math.abs_value
// xylem:function abs_value_php

function abs_value_php($value)
{
    if ($value < 0) {
        return -$value;
    }
    return $value;
}
