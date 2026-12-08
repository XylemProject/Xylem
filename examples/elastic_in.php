<?php
// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_php

function elastic_in_php($t)
{
    if ($t == 0) {
        return 0;
    }
    if ($t == 1) {
        return 1;
    }
    return -(2 ** (10 * $t - 10)) * ($t * 10 - 10.75) ** 0.5;
}
