/* An object-file exercise, not a bootable kernel.
 * cc -ffreestanding -c tinykernel.c -o tinykernel.o
 */
volatile unsigned int marker;

void kernel_entry(void)
{
    marker = 0x1234u;
    for (;;) {
        /* No boot protocol, stack setup, console, or scheduler yet. */
    }
}
