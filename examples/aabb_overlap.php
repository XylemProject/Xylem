<?php
// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_php

function aabb_overlap_php($ax, $ay, $aw, $ah, $bx, $by, $bw, $bh)
{
    return $ax < $bx + $bw && $ax + $aw > $bx && $ay < $by + $bh && $ay + $ah > $by;
}
