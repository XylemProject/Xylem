<?php
// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_php

function ray_aabb_php($rx, $ry, $rdx, $rdy, $ax, $ay, $aw, $ah)
{
    $t_min = 0.0;
    $t_max = INF;
    if ($rdx == 0) {
        if ($rx < $ax || $rx > $ax + $aw) {
            return -1.0;
        }
    } else {
        // (float): Python's / is true division; PHP int / int can stay int.
        $t1 = (float)($ax - $rx) / $rdx;
        $t2 = (float)($ax + $aw - $rx) / $rdx;
        if ($t1 > $t2) {
            [$t1, $t2] = [$t2, $t1];
        }
        $t_min = max($t_min, $t1);
        $t_max = min($t_max, $t2);
        if ($t_min > $t_max) {
            return -1.0;
        }
    }
    if ($rdy == 0) {
        if ($ry < $ay || $ry > $ay + $ah) {
            return -1.0;
        }
    } else {
        $t1 = (float)($ay - $ry) / $rdy;
        $t2 = (float)($ay + $ah - $ry) / $rdy;
        if ($t1 > $t2) {
            [$t1, $t2] = [$t2, $t1];
        }
        $t_min = max($t_min, $t1);
        $t_max = min($t_max, $t2);
        if ($t_min > $t_max) {
            return -1.0;
        }
    }
    return $t_min;
}
