# xylem:job xylem:math.inverse_lerp_unclamped
# xylem:function inverse_lerp_unclamped_pl

sub inverse_lerp_unclamped_pl {
    my ($a_, $b_, $x) = @_;
    if ($a_ == $b_) {
        return undef;
    }
    return ($x - $a_) / ($b_ - $a_);
}
