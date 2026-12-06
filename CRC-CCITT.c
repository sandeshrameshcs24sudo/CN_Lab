#include <stdio.h>
#include <string.h>
void crcDivision(char data[], char generator[], int dataLen, int genLen)
{
int i, j;
for (i = 0; i <= dataLen - genLen; i++)
{
if (data[i] == '1')
{
for (j = 0; j < genLen; j++)
{
data[i + j] =
(data[i + j] == generator[j]) ? '0' : '1';
}
}
}
}
int main()
{
char generator[50], message[100];
char temp[150], received[150];
int msgLen, genLen, i, error = 0;
printf("Enter the generation polynomial:\n");
scanf("%s", generator);
genLen = strlen(generator);
printf("Generator polynomial is CRC-CCITT: %s\n", generator);
printf("Enter the message:\n");
scanf("%s", message);
msgLen = strlen(message);
// Append zeros to the message
strcpy(temp, message);
for (i = 0; i < genLen - 1; i++)
{

temp[msgLen + i] = '0';
}
temp[msgLen + genLen - 1] = '\0';
printf("\nMessage polynomial appended with zeros:\n");
printf("%s\n", temp);
// Perform CRC division
crcDivision(temp, generator, strlen(temp), genLen);
// Extract checksum
printf("Checksum (remainder):\n");
for (i = msgLen; i < msgLen + genLen - 1; i++)
{
printf("%c", temp[i]);
}
// Append checksum to original message
printf("\n\nMessage with checksum appended:\n");
for (i = 0; i < msgLen; i++)
printf("%c", message[i]);
for (i = msgLen; i < msgLen + genLen - 1; i++)
message[i] = temp[i];
message[msgLen + genLen - 1] = '\0';
printf("%s\n", "");
printf("%s\n", message);
// Receive the transmitted message
printf("Enter the received message:\n");
scanf("%s", received);
// Perform CRC checking
strcpy(temp, received);
crcDivision(temp, generator, strlen(temp), genLen);
// Check remainder
for (i = strlen(received) - genLen + 1;
i < strlen(received); i++)
{
if (temp[i] != '0')
{
error = 1;
break;

}
}
if (error == 0)
printf("Received polynomial is error-free\n");
else
printf("Received polynomial contains error\n");
return 0;
}
