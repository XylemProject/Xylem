<?php
// xylem:job xylem:math.log10
// xylem:function log10_php

function log10_php($x)
{
    if ($x <= 0) {
        return null;
    }
    return log10($x);
}
