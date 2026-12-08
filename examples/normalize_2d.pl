# xylem:job xylem:math.normalize_2d
# xylem:function normalize_2d_pl

sub normalize_2d_pl {
    my ($x, $y) = @_;
    my $length = sqrt($x * $x + $y * $y);
    return (0.0, 0.0) if $length == 0;
    return ($x / $length, $y / $length);
}
