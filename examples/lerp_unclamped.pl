# xylem:job xylem:math.lerp_unclamped
# xylem:function lerp_unclamped_pl

sub lerp_unclamped_pl {
    my ($a_, $b_, $t) = @_;
    return $a_ + ($b_ - $a_) * $t;
}
