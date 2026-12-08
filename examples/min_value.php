<?php
// xylem:job xylem:math.min_value
// xylem:function min_value_php

function min_value_php($left, $right)
{
    if ($left < $right) {
        return $left;
    }
    return $right;
}
