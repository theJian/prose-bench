package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Console client for the {@link com.saif.tcp.server.Main echo server}. Start the
 * server first. {@link #main(String[])} connects to {@code localhost:5000}. For
 * each ordinary console line, it sends the line, waits for the server's reply,
 * and prints it before prompting again. Enter {@code exit} to tell the server
 * to end the session.
 */
public class Main {

    /**
     * After sending a line that lowercases to {@code exit} in the default locale,
     * the client closes the connection without reading a reply.
     *
     * <p>A 5,000 ms socket read timeout prints a message and ends the session.
     * Other I/O errors during socket setup, reads, or close print a client error
     * and end the session. Socket setup fails if no server is listening.
     * The request writer suppresses write I/O errors.
     *
     * <p>If a reply read reaches end of stream, the client prints {@code null}
     * and prompts again.
     *
     * @param args ignored command-line arguments
     * @throws java.util.NoSuchElementException if the console reaches end of input
     *         before the exit command. The client closes the socket as the exception propagates.
     */
    public static void main(String[] args) {
        Scanner console = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader replies = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter requests = new PrintWriter(socket.getOutputStream(), true);
            String requestLine;
            do {
                System.out.println("Enter string: ");
                requestLine = console.nextLine();
                requests.println(requestLine);
                if (!requestLine.toLowerCase().equals("exit")) {
                    String replyLine = replies.readLine();
                    System.out.println(replyLine);
                }
            } while (!requestLine.toLowerCase().equals("exit"));

        } catch (SocketTimeoutException s) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
