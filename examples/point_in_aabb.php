<?php
// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_php

function point_in_aabb_php($px, $py, $ax, $ay, $aw, $ah)
{
    return $ax <= $px && $px <= $ax + $aw && $ay <= $py && $py <= $ay + $ah;
}
