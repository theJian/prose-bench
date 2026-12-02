package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Runs the console client for the line-based TCP echo server at {@code localhost:5000}. Start
 * {@link com.saif.tcp.server.Main} before running {@link #main(String[])}. The client
 * sends lines from standard input and prints the echoes to standard output until you
 * enter {@code exit}.
 */
public class Main {

    /**
     * Enter {@code exit} to send that line and close the connection without waiting for
     * a reply. The client recognizes the command by lowercasing the line using the
     * default locale.
     *
     * <p>A five-second socket read timeout ends the session and prints
     * {@code The socket timed out}. Other socket I/O exceptions, including a failed
     * connection, end the session and print an error prefixed with {@code Client Error:}.
     * If a reply read reaches end of input without reading any characters, the client
     * prints {@code null} and prompts for the next line.
     *
     * @param args unused command-line arguments
     * @throws java.util.NoSuchElementException if standard input ends while waiting for a line
     */
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader serverReplies = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter serverRequests = new PrintWriter(socket.getOutputStream(), true);
            String request;
            do {
                System.out.println("Enter string: ");
                request = scanner.nextLine();
                serverRequests.println(request);
                if (!request.toLowerCase().equals("exit")) {
                    String reply = serverReplies.readLine();
                    System.out.println(reply);
                }
            } while (!request.toLowerCase().equals("exit"));

        } catch (SocketTimeoutException e) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
