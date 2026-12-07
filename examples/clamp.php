<?php
// xylem:job xylem:util.clamp
// xylem:function clamp_php

function clamp_php($value, $minimum, $maximum)
{
    if ($value < $minimum) {
        return $minimum;
    }
    if ($value > $maximum) {
        return $maximum;
    }
    return $value;
}
