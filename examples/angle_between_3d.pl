# xylem:job xylem:math.angle_between_3d
# xylem:function angle_between_3d_pl

sub angle_between_3d_pl {
    my ($x1, $y1, $z1, $x2, $y2, $z2) = @_;
    my $cx = $y1 * $z2 - $z1 * $y2;
    my $cy = $z1 * $x2 - $x1 * $z2;
    my $cz = $x1 * $y2 - $y1 * $x2;
    return atan2(sqrt($cx * $cx + $cy * $cy + $cz * $cz), $x1 * $x2 + $y1 * $y2 + $z1 * $z2);
}
