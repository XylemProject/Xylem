<?php
// xylem:job xylem:math.circ_in
// xylem:function circ_in_php

function circ_in_php($t)
{
    return 1 - (1 - $t) ** 0.5;
}
