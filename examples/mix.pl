# xylem:job xylem:math.mix
# xylem:function mix_pl

sub mix_pl {
    my ($a_, $b_, $t) = @_;
    return $a_ + ($b_ - $a_) * $t;
}
