# xylem:job xylem:math.smooth_min
# xylem:function smooth_min_pl

sub smooth_min_pl {
    my ($a_, $b_, $k) = @_;
    if ($k <= 0) {
        return $b_ < $a_ ? $b_ : $a_;
    }
    my $v = $k - abs($a_ - $b_);
    my $h = (0 > $v ? 0 : $v) / $k;
    return ($b_ < $a_ ? $b_ : $a_) - $h * $h * $k * 0.25;
}
