# xylem:job xylem:math.normalize_3d
# xylem:function normalize_3d_pl

sub normalize_3d_pl {
    my ($x, $y, $z) = @_;
    my $length = sqrt($x * $x + $y * $y + $z * $z);
    return (0.0, 0.0, 0.0) if $length == 0;
    return ($x / $length, $y / $length, $z / $length);
}
