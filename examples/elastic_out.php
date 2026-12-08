<?php
// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_php

function elastic_out_php($t)
{
    if ($t == 0) {
        return 0;
    }
    if ($t == 1) {
        return 1;
    }
    return 2 ** (-10 * $t) * ($t * 10 - 0.75) ** 0.5 + 1;
}
