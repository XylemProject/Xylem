# xylem:job xylem:math.hypot3
# xylem:function hypot3_pl

sub hypot3_pl {
    my ($a_, $b_, $c) = @_;
    return sqrt($a_ * $a_ + $b_ * $b_ + $c * $c);
}
