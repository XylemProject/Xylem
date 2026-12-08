# xylem:job xylem:math.saturate01
# xylem:function saturate01_pl

sub saturate01_pl {
    my ($x) = @_;
    my $m = $x > 0 ? $x : 0;
    return $m < 1 ? $m : 1;
}
