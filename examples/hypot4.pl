# xylem:job xylem:math.hypot4
# xylem:function hypot4_pl

sub hypot4_pl {
    my ($a_, $b_, $c, $d) = @_;
    return sqrt($a_ * $a_ + $b_ * $b_ + $c * $c + $d * $d);
}
