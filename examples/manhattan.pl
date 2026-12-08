# xylem:job xylem:math.manhattan
# xylem:function manhattan_pl

sub manhattan_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    return abs($x2 - $x1) + abs($y2 - $y1);
}
