# xylem:job xylem:math.approach
# xylem:function approach_pl

sub approach_pl {
    my ($current, $target, $step) = @_;
    if ($step < 0) {
        $step = -$step;
    }
    if ($current < $target) {
        my $next_value = $current + $step;
        if ($next_value > $target) {
            return $target;
        }
        return $next_value;
    }
    my $next_value = $current - $step;
    if ($next_value < $target) {
        return $target;
    }
    return $next_value;
}
