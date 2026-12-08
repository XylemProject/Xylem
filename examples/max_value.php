<?php
// xylem:job xylem:math.max_value
// xylem:function max_value_php

function max_value_php($left, $right)
{
    if ($left > $right) {
        return $left;
    }
    return $right;
}
