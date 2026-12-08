<?php
// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_php

function apply_drag_php($velocity, $drag, $dt)
{
    return $velocity * (1 - $drag * $dt);
}
