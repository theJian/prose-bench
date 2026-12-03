package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Console entry point for the line echo client. {@link #main(String[])} connects
 * to the {@link com.saif.tcp.server.Main echo server} at {@code localhost:5000},
 * sends one console line at a time, and reads and prints one reply before the
 * next prompt. After sending {@code exit}, the client closes the connection
 * before reading a reply.
 */
public class Main {

    /**
     * Runs one console session. A line that lowercases to {@code exit} under the
     * default locale closes the connection without waiting for a reply. Each
     * blocking socket read has a five-second timeout. If it expires, the client
     * reports the timeout and closes the connection. If the reply stream reaches
     * end of input, the client prints {@code null} and prompts again.
     *
     * @param args command-line arguments, which are ignored
     * @throws java.util.NoSuchElementException if console input ends before an
     *         {@code exit} line. The client attempts to close the socket before
     *         the exception propagates.
     */
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);
            String toServer;
            do {
                System.out.println("Enter string: ");
                toServer = scanner.nextLine();
                output.println(toServer);
                if (!toServer.toLowerCase().equals("exit")) {
                    String fromServer = input.readLine();
                    System.out.println(fromServer);
                }
            } while (!toServer.toLowerCase().equals("exit"));

        } catch (SocketTimeoutException s) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
