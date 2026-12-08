# xylem:job xylem:math.inverse_lerp
# xylem:function inverse_lerp_pl

sub inverse_lerp_pl {
    my ($a_, $b_, $x) = @_;
    return ($x - $a_) / ($b_ - $a_);
}
