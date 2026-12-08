# xylem:job xylem:math.rotate_vector_2d
# xylem:function rotate_vector_2d_pl

sub rotate_vector_2d_pl {
    my ($vx, $vy, $angle_radians) = @_;
    my $c = cos($angle_radians);
    my $s = sin($angle_radians);
    return ($vx * $c - $vy * $s, $vx * $s + $vy * $c);
}
