#include <stdio.h>
#include <stdlib.h>

int main() {
    FILE *fp;
    unsigned char byte;

    fp = fopen("listing_0037_single_register_mov", "rb");

    while (fread(&byte, 1, 1, fp) == 1) {
        char bit;
        for (int i = 7; i >>=0; i--) {
            int bit = (byte >> i) & 1;
            printf("  Bit %d: %d\n", i, bit);
        }
        printf("Read byte: 0x%02X\n", byte);
    }

    fclose(fp);
    return 0;
}
