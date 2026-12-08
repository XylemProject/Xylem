<?php
// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_php

function spring_damper_php($current, $target, $velocity, $k, $damping, $dt)
{
    $accel = $k * ($target - $current) - $damping * $velocity;
    $new_velocity = $velocity + $accel * $dt;
    $new_current = $current + $new_velocity * $dt;
    return [$new_current, $new_velocity];
}
