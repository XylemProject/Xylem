<?php
// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_php

function exp_decay_php($value, $rate, $t)
{
    return $value * exp(-$rate * $t);
}
