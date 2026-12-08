<?php
// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_php

function apply_gravity_php($velocity_y, $gravity, $dt)
{
    return $velocity_y + $gravity * $dt;
}
